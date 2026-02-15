package config

import (
	"errors"
	"io/ioutil"
	"strings"
	"time"

	"gopkg.in/yaml.v3"
)

type TagConfig struct {
	NodeID  string `yaml:"node_id"`
	Ingenio string `yaml:"ingenio"`
	Proceso string `yaml:"proceso"`
	Alias   string `yaml:"alias"`
	Unidad  string `yaml:"unidad"`
}

type Config struct {
	CacheTTL          int         `yaml:"cache_ttl"`
	OPCUAEndpoint     string      `yaml:"opcua_endpoint"`
	OPCUATimeout      int         `yaml:"opcua_timeout"`
	WorkerPool        int         `yaml:"worker_pool"`
	ReadInterval      int         `yaml:"read_interval"`
	DatabaseURL       string      `yaml:"database_url"`
	DynamicDiscovery  bool        `yaml:"dynamic_discovery"`
	DiscoveryInterval int         `yaml:"discovery_interval"` // segundos
	Tags              []TagConfig `yaml:"tags"`
	loadedAt          time.Time
}

func Load(path string) (*Config, error) {
	b, err := ioutil.ReadFile(path)
	if err != nil {
		return nil, err
	}
	var cfg Config
	if err := yaml.Unmarshal(b, &cfg); err != nil {
		return nil, err
	}
	// Sanitizar endpoint para evitar resolución IPv6 (::1) si el server sólo está en IPv4
	if strings.Contains(cfg.OPCUAEndpoint, "localhost") {
		cfg.OPCUAEndpoint = strings.Replace(cfg.OPCUAEndpoint, "localhost", "127.0.0.1", 1)
	}
	if len(cfg.Tags) == 0 {
		return nil, errors.New("no tags configured")
	}
	if cfg.WorkerPool <= 0 {
		cfg.WorkerPool = 2
	}
	if cfg.ReadInterval <= 0 {
		cfg.ReadInterval = 5
	}
	if cfg.OPCUATimeout <= 0 {
		cfg.OPCUATimeout = 5
	}
	cfg.loadedAt = time.Now()
	return &cfg, nil
}

func (c *Config) Expired() bool {
	if c.CacheTTL <= 0 { // no expira
		return false
	}
	return time.Since(c.loadedAt) > time.Duration(c.CacheTTL)*time.Second
}
